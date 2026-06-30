package com.working.demo.entity.vo.activity;

import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
public class ActivityVO {

    private Integer id;

    private String activityId;

    private String title;

    private String coverImage;

    private LocalDateTime startTime;

    private LocalDateTime endTime;

    private LocalDateTime signupStartTime;

    private LocalDateTime signupEndTime;

    private String dateText;

    private String signupDateText;

    private String address;

    private String targetUser;

    private String contactName;

    private String contactPhone;

    private BigDecimal amount;

    private String priceText;

    private Integer signupCount;

    private Integer signupLimit;

    private String countText;

    private String statusText;

    private String statusCode;

    private Integer remainingCount;

    private Boolean full;

    private Boolean ended;

    private Boolean userRegistered;

    private Boolean canRegister;

    private Boolean canCancel;

    private String buttonText;

    private String description;

    private String rule;

    private String variant;
}
