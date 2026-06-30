package com.working.demo.entity.po;

import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
public class ActivityPO {

    private Integer id;

    private String activityId;

    private String title;

    private String coverImage;

    private LocalDateTime startTime;

    private LocalDateTime endTime;

    private LocalDateTime signupStartTime;

    private LocalDateTime signupEndTime;

    private String address;

    private String targetUser;

    private String contactName;

    private String contactPhone;

    private BigDecimal amount;

    private Integer signupCount;

    private Integer signupLimit;

    private String description;

    private String rule;

    private String variant;

    private Integer status;

    private Integer sort;

    private LocalDateTime createTime;

    private LocalDateTime updateTime;
}
