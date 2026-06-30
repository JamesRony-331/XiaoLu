package com.working.demo.mapper;

import com.working.demo.entity.po.ActivityPO;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

@Mapper
public interface ActivityMapper {

    List<ActivityPO> selectActiveList(@Param("keyword") String keyword);

    ActivityPO selectByActivityId(@Param("activityId") String activityId);

    int updateSignupCount(@Param("activityId") String activityId, @Param("delta") Integer delta);
}
